    // app.js
    const express = require('express');
    const app = express();
    const port = process.env.PORT || 3000;

    app.get('/', (req, res) => {
      res.send('Hello from Node.js API in Docker!');
    });

    app.listen(port, () => {
      console.log(`API listening on port ${port}`);
    });