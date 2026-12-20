SHAKESPEARE_PATH=shakespeare/modified-parser.py

all: install c

install: install-lci install-shakespeare

install-lci:
	if ! [ -f lci/lci ]; then \
	git clone https://github.com/justinmeza/lci.git ; \
	cd lci ; \
	cmake . -DCMAKE_POLICY_VERSION_MINIMUM=3.5 ; \
	make ; \
	fi ; \
	echo "Created LOLCODE interpreter lci/lci."

install-shakespeare:
	python3 -m venv .env ; \
	source .env/bin/activate ; \
	python3 -m pip install git+https://github.com/zmbc/shakespearelang.git@0bfaff901b7eb5d5640bccdd294de7db50b647e6 ; \
	cp $$(pwd)/$(SHAKESPEARE_PATH) $$(python3 -m pip show shakespearelang | grep Location | cut -d ' ' -f 2)/shakespearelang ; \
	deactivate

c:
	gcc -o c/hello c/hello.c
