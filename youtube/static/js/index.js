// your .js file
function handleSubmit() {
console.log("aaaaaa")
    const formData = new FormData(document.getElementById('my-form'));

  fetch( {
    method: 'POST',
    body: formData,
    headers: { 'X-CSRFToken': getCookie('csrftoken') },
  })
  console.log("vvvvv")
    .then(res => res.json())
    .then(data => showAlert(data));
}