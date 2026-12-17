.PHONY: build-front-end
build-front-end:
	docker build -t front-end ./nextjs-front-end

.PHONY: build-back-end
build-back-end:
	docker build -t back-end ./python-fastapi-s3aws-api

.PHONY: run-back-end
run-back-end:
	docker run --rm \
	--name back-end \
	--env-file ./python-fastapi-s3aws-api/.env.local \
	-p 8000:8000 \
	back-end

.PHONY: run-front-end
run-front-end:
	docker run --rm \
	--name front-end \
	--add-host=host.docker.internal:host-gateway \
	-e API_URL=http://host.docker.internal:8000/generate-qr/ \
	-p 3000:3000 \
	front-end

.PHONY: run-both
run-both:
	$(MAKE) run-back-end & \
	$(MAKE) run-front-end