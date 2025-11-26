document.addEventListener('DOMContentLoaded', function () {
  var overlay = document.getElementById('confirmOverlay');
  var cancelBtn = document.getElementById('confirmCancel');
  var form = document.getElementById('confirmDeleteForm');
  var okBtn = document.getElementById('confirmOk');
  var pendingAction = null;
  var listUrl = overlay && overlay.getAttribute('data-list-url');

  function openConfirm(actionUrl) {
    pendingAction = actionUrl;
    form.setAttribute('action', actionUrl);
    overlay.style.display = 'block';
  }

  function closeConfirm() {
    overlay.style.display = 'none';
    pendingAction = null;
    form.removeAttribute('action');
  }

  document.body.addEventListener('click', function (e) {
    var clickable = e.target && e.target.closest('[data-action]');
    if (!clickable) return;
    var actionUrl = clickable.getAttribute('data-action');
    if (!actionUrl) return;
    e.preventDefault();
    openConfirm(actionUrl);
  });

  cancelBtn.addEventListener('click', function (e) {
    e.preventDefault();
    closeConfirm();
  });

  if (okBtn) {
    okBtn.addEventListener('click', function (e) {
      e.preventDefault();
      if (!pendingAction) return;
      fetch(pendingAction, { method: 'POST' })
        .then(function () { window.location.href = listUrl || '/evaluated'; })
        .catch(function () { closeConfirm(); });
    });
  }
});