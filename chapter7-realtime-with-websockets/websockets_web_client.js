// to interact with the websocket server, you'll need a WebSocket client. 
// most modern browsers support websocket API.

const socket = new WebSocket('ws://localhost:8000/ws');

socket.addEventListener('open', () => {
    console.log("WebSocket connected");
    socket.send('Hello from client');
});

socket.addEventListener('message', (event) => {
    console.log('Received message: ', event.data);
});