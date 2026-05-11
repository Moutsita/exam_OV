# Utilisation de Nginx (image officielle sur Docker Hub)
FROM nginx:alpine

# Création d'un utilisateur non-root pour la sécurité (exigence examen)
RUN touch /var/run/nginx.pid && \
    chown -R nginx:nginx /var/run/nginx.pid /var/cache/nginx /var/log/nginx /etc/nginx/conf.d

USER nginx

# Copie des fichiers HTML et JS vers le dossier par défaut de Nginx
COPY ./frontend /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]