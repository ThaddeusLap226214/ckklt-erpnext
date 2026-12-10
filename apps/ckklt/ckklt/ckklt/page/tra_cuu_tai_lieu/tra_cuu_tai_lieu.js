frappe.pages["tra-cuu-tai-lieu"].on_page_load = function (wrapper) {
	const page = frappe.ui.make_app_page({
		parent: wrapper,
		title: "Tra cứu tài liệu xưởng (CKKLT)",
		single_column: true,
	});

	const $container = $(`
		<div class="ckklt-rag-page" style="max-width: 820px; margin: 20px auto; padding: 16px;">
			<div class="card p-4 shadow-sm">
				<label for="rag-question" style="font-size: 1.1rem; font-weight: 600;">
					Đặt câu hỏi về quy trình (SOP), an toàn lao động (QCVN), máy móc:
				</label>
				<div class="input-group mt-2">
					<input id="rag-question" type="text" class="form-control form-control-lg"
						placeholder="Ví dụ: Hàn MIG cần trang bị bảo hộ gì?" />
					<div class="input-group-append">
						<button id="rag-mic-btn" class="btn btn-outline-secondary btn-lg" type="button" title="Nói tiếng Việt">
							🎤
						</button>
						<button id="rag-ask-btn" class="btn btn-primary btn-lg" type="button">
							Hỏi trợ lý
						</button>
					</div>
				</div>
				<div id="rag-status" class="text-muted mt-2" style="display:none;">Đang tra cứu tài liệu...</div>
			</div>

			<div id="rag-result" class="card p-4 mt-3 shadow-sm" style="display:none;">
				<h5 class="mb-2">Câu trả lời</h5>
				<div id="rag-answer" style="font-size: 1.05rem; line-height: 1.6; white-space: pre-wrap;"></div>
				<hr />
				<h6>Nguồn trích dẫn</h6>
				<ul id="rag-sources" class="list-unstyled mb-0"></ul>
			</div>
		</div>
	`).appendTo(page.body);

	const $input = $container.find("#rag-question");
	const $btn = $container.find("#rag-ask-btn");
	const $mic = $container.find("#rag-mic-btn");
	const $status = $container.find("#rag-status");
	const $result = $container.find("#rag-result");
	const $answer = $container.find("#rag-answer");
	const $sources = $container.find("#rag-sources");

	function guiCauHoi() {
		const cau_hoi = ($input.val() || "").trim();
		if (!cau_hoi) return;

		$status.show();
		$result.hide();
		$btn.prop("disabled", true);

		frappe.call({
			method: "ckklt.rag_api.hoi_tai_lieu",
			args: { cau_hoi: cau_hoi },
			callback: function (r) {
				$status.hide();
				$btn.prop("disabled", false);
				if (!r.message) return;

				$answer.text(r.message.tra_loi || "");
				$sources.empty();

				const nguon = r.message.nguon || [];
				if (nguon.length === 0) {
					$sources.append("<li class='text-muted'>Không có nguồn trích dẫn.</li>");
				} else {
					nguon.forEach((n) => {
						const lien_ket = "/api/method/ckklt.rag_api.tai_tep?tai_lieu=" + encodeURIComponent(n.tai_lieu);
						$sources.append(
							`<li class="mb-2 p-2 bg-light rounded">
								<a href="${lien_ket}" target="_blank" rel="noopener"><strong>${frappe.utils.escape_html(n.tai_lieu)}</strong></a> (Trang ${n.trang})<br/>
								<small class="text-muted">${frappe.utils.escape_html(n.trich || "")}</small>
							</li>`
						);
					});
				}
				$result.show();
			},
			error: function () {
				$status.hide();
				$btn.prop("disabled", false);
			},
		});
	}

	$btn.on("click", guiCauHoi);
	$input.on("keypress", function (e) {
		if (e.which === 13) guiCauHoi();
	});

	// Hỗ trợ giọng nói tiếng Việt (Bước 12 - Web Speech API)
	const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
	if (SpeechRecognition) {
		const recognition = new SpeechRecognition();
		recognition.lang = "vi-VN";
		recognition.interimResults = false;
		$mic.on("click", function () {
			recognition.start();
		});
		recognition.onresult = function (event) {
			const text = event.results[0][0].transcript;
			$input.val(text);
			guiCauHoi();
		};
	} else {
		$mic.hide();
	}
};
