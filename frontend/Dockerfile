# ==================================
# Stage 1: Build React application
# ==================================

FROM node:20-alpine AS builder

WORKDIR /app

COPY package*.json ./

RUN npm install

COPY . .

ARG VITE_VOTING_API_URL
ARG VITE_RESULTS_API_URL

ENV VITE_VOTING_API_URL=$VITE_VOTING_API_URL
ENV VITE_RESULTS_API_URL=$VITE_RESULTS_API_URL

RUN npm run build


# ==================================
# Stage 2: Production runtime
# ==================================

FROM nginx:alpine

# Remove default Nginx website
RUN rm -rf /usr/share/nginx/html/*

# Copy production React build
COPY --from=builder /app/dist /usr/share/nginx/html

# Copy Nginx configuration
COPY default.conf.template /etc/nginx/templates/default.conf.template

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]