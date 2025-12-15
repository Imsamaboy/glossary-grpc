## RPC. gRPC. Protobuf (Отчёт)

### Шаги работы

1. Реализуйте задание практики, опубликованное по ссылке, с использованием gRPC, protobuf, предоставьте ссылку на репозиторий GitHub со всеми необходимыми компонентами для развертывания.
2. В репозитории отразите отчет с помощью файла с разметкой Markdown, где демонстрировался бы процесс развертывания и работы сервиса.

### Описание выполнения работы

1. Разработка rest-api приложения

https://github.com/Imsamaboy/glossary-rest

2. Структура файлов разработанного приложения

![Пример](imgs/2.3.png) 

3. Инструкция по запуску приложения

3.1. Создание и активация виртуального окружения Python:

```
python -m venv venv
source venv/bin/activate
```

3.2. Установка пакетов:

```
pip install -r requirements.txt
```

3.3. Генерация на основе protobuf-файлов:

```
python generate_proto.py
```

3.4. Запуск скрипта сервера:

```
python -m src.server
```

![Пример](imgs/2.1.png) 

3.5. Запуск скрипта клиента (в отдельном терминале):

```
python -m src.client
```

![Пример](imgs/2.2.png)

### Исследовательская задача

> Cравнение реализаций микросервисной архитектуры с помощью подходов REST и RPC, GraphQL

1. [REST API vs GraphQL: в чём между ними разница](https://habr.com/ru/companies/ru_mts/articles/766428/)
2. [Survey on application programming interfaces in software defined networks and network function virtualization](https://www.sciencedirect.com/science/article/pii/S2666285X21000467?via%3Dihub)
3. [Performance evaluation of microservices communication with REST, GraphQL, and gRPC](https://www.semanticscholar.org/paper/Performance-evaluation-of-microservices-with-REST,-Niswar-Safruddin/8526bef65e8d241155be2ce807989afc146f0b18)
4. [От REST к gRPC и GraphQL: современный подход к API](https://habr.com/ru/articles/961000/)

### Краткое резюме:

Статьи и исследования подчеркивают преимущества gRPC в производительности для микросервисов, гибкость GraphQL для клиентских запросов и простоту REST, но с проблемами over/under-fetching. Ключевые выводы основаны на сравнениях скорости, трафика и архитектуры.​

REST использует множественные эндпоинты, что приводит к избыточной (over-fetching) или недостаточной выборке данных, требуя дополнительных запросов. GraphQL решает это одним запросом с выбором полей, агрегируя данные из разных источников, но сложнее в кэшировании и обработке ошибок. Рекомендуется GraphQL для гибких фронтенд-запросов, REST — для простого CRUD.​

gRPC превосходит REST по скорости (HTTP/2 + protobuf экономит трафик в 10 раз), поддерживает стриминг и подходит для межсервисного общения в микросервисах. GraphQL дополняет как фасад для клиентов, избегая over-fetching; гибрид (GraphQL/REST снаружи, gRPC внутри) обеспечивает баланс производительности и удобства.​

gRPC показывает наименьшее время отклика, за ним REST, GraphQL — худший из-за CPU-нагрузки на резолверы. Тестирование в микросервисах с Redis/MySQL подтверждает gRPC как оптимальный для высоких нагрузок, GraphQL — для агрегации.​

В SDN/NFV-сетях REST доминирует по простоте, но gRPC/GraphQL лучше масштабируются; миграция на GraphQL ускоряет в 2/3 случаев, но уступает при >3000 RPS. Общий тренд: gRPC для бэкенда, GraphQL — для фронта.