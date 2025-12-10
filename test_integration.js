// Test the integration between frontend and backend
fetch('http://localhost:8004/api/v1/posts/generate-public', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    topic: 'Web Development',
    tone: 'professional',
    audience: 'developers'
  })
})
.then(response => response.json())
.then(data => {
  console.log('Success:', data);
})
.catch((error) => {
  console.error('Error:', error);
});