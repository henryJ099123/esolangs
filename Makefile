all: install-lci c

install-lci:
	if ! [ -f lci/lci ]; then \
	git clone https://github.com/justinmeza/lci.git ; \
	cd lci ; \
	cmake . -DCMAKE_POLICY_VERSION_MINIMUM=3.5 ; \
	make ; \
	fi ; \
	echo "Created LOLCODE interpreter lci/lci."

c:
	gcc -o c/hello c/hello.c
