FROM node:20-slim

WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm install

# Copy application code
COPY src/ ./src/

# Expose port
EXPOSE 3001

# Run the application
CMD ["npm", "start"]
