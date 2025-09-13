"""
ASGI config for mysite project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')

application = get_asgi_application()






# export OTEL_EXPORTER_OTLP_ENDPOINT="http://otelcol.apitoolkit.io:4317"
# export OTEL_SERVICE_NAME="my-service" # Specifies the name of the service.
# export OTEL_RESOURCE_ATTRIBUTES="at-project-key=z6EYf5FMa3gzzNUfgKZsHjtN9GLETNaev7/v0LkNozFQ89nH" # Adds your API KEY to the resource.
# export OTEL_EXPORTER_OTLP_PROTOCOL="grpc" # Specifies the protocol to use for the OpenTelemetry exporter.
# export OTEL_PYTHON_LOGGING_AUTO_INSTRUMENTATION_ENABLED=true # enable logging auto instrumentation
# export DJANGO_SETTINGS_MODULE=mysite.settings #

# export OTEL_PYTHON_EXCLUDED_URLS="/static/admin/css/login.css,/static/admin/css/responsive.css"