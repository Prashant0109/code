    # Use an official Node.js runtime as a parent image
    FROM node:alpine

    # Set the working directory in the container
    WORKDIR /app

    # Copy package.json and package-lock.json to install dependencies
    COPY package*.json ./

    # Install dependencies
    RUN npm install

    # Copy the rest of your application's source code
    COPY . .

    # Expose the port your app listens on
    EXPOSE 3000

    # Define the command to run your application
    CMD ["node", "app.js"]