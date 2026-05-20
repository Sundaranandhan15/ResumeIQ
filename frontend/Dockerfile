FROM node:20-alpine

WORKDIR /app

# Copy package configurations and install dependencies
COPY package.json .
RUN npm install

# Copy all source files
COPY . .

# Expose Vite dev server port
EXPOSE 5173

# Run the dev server and expose it on all interfaces
CMD ["npm", "run", "dev", "--", "--host"]
