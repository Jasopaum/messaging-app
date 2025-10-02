DATA_DUMP_FILE=data/data_dump.json

dump:
	python manage.py dumpdata messaging auth.user > ${DATA_DUMP_FILE}

load:
	python manage.py loaddata ${DATA_DUMP_FILE}

runserver:
	python manage.py runserver

start: load runserver
	