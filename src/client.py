from __future__ import print_function

import grpc

from .generated import glossary_pb2
from .generated import glossary_pb2_grpc


GRPC_ADDRESS = "localhost:50051"


def handle_rpc_error(error: grpc.RpcError) -> None:
    print(f"Ошибка RPC: {error.details()}")


def print_term(keyword: str, term: glossary_pb2.Term) -> None:
    print(f"{keyword}: {term.title}")
    print(f"Определение: {term.definition}")
    if term.source_link:
        print(f"Источник: {term.source_link}")
    print()


def fetch_all_terms(stub: glossary_pb2_grpc.GlossaryServiceStub) -> None:
    print("--- Получение всех терминов ---")
    try:
        response = stub.GetAllTerms(glossary_pb2.GetAllTermsRequest())
        for keyword, term in response.terms.items():
            print_term(keyword, term)
    except grpc.RpcError as error:
        handle_rpc_error(error)


def fetch_single_term(
    stub: glossary_pb2_grpc.GlossaryServiceStub,
    keyword: str,
) -> None:
    print(f"--- Получение одного термина - '{keyword}' ---")
    try:
        response = stub.GetTerm(
            glossary_pb2.GetTermRequest(keyword=keyword)
        )
        print(f"Найден термин: {response.term.title}")
        print(f"Определение: {response.term.definition}")
    except grpc.RpcError as error:
        handle_rpc_error(error)


def create_term(
    stub: glossary_pb2_grpc.GlossaryServiceStub,
    keyword: str,
    title: str,
    definition: str,
    source_link: str,
) -> None:
    print("--- Создание нового термина ---")
    try:
        term = glossary_pb2.Term(
            title=title,
            definition=definition,
            source_link=source_link,
        )
        response = stub.CreateTerm(
            glossary_pb2.CreateTermRequest(
                keyword=keyword,
                term=term,
            )
        )
        print(f"Создан термин: {response.term.title}")
    except grpc.RpcError as error:
        handle_rpc_error(error)


def update_term_definition(
    stub: glossary_pb2_grpc.GlossaryServiceStub,
    keyword: str,
    new_definition: str,
) -> None:
    print("--- Обновление термина ---")
    try:
        response = stub.UpdateTerm(
            glossary_pb2.UpdateTermRequest(
                keyword=keyword,
                definition=new_definition,
            )
        )
        print(f"Обновлен термин: {response.term.title}")
        print(f"Новое определение: {response.term.definition}")
    except grpc.RpcError as error:
        handle_rpc_error(error)


def delete_term(
    stub: glossary_pb2_grpc.GlossaryServiceStub,
    keyword: str,
) -> None:
    print("--- Удаление термина ---")
    try:
        response = stub.DeleteTerm(
            glossary_pb2.DeleteTermRequest(keyword=keyword)
        )
        print(f"Удален термин: {response.term.title}")
    except grpc.RpcError as error:
        handle_rpc_error(error)


def run() -> None:
    with grpc.insecure_channel(GRPC_ADDRESS) as channel:
        glossary_stub = glossary_pb2_grpc.GlossaryServiceStub(channel)

        fetch_all_terms(glossary_stub)
        print("\n")

        fetch_single_term(glossary_stub, keyword="fps")
        print("\n")

        create_term(
            stub=glossary_stub,
            keyword="lcp",
            title="lcp",
            definition="Largest Contentful Paint - метрика производительности веб-страниц",
            source_link="https://web.dev/lcp/",
        )
        print("\n")

        update_term_definition(
            stub=glossary_stub,
            keyword="lcp",
            new_definition=(
                "Largest Contentful Paint - метрика производительности веб-страниц (ОБНОВЛЕНО)"
            ),
        )
        print("\n")

        delete_term(glossary_stub, keyword="lcp")


if __name__ == "__main__":
    run()
