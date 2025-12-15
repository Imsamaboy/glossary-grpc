from concurrent import futures
from typing import Dict

import logging
import grpc

from .generated import glossary_pb2
from .generated import glossary_pb2_grpc


LOGGER = logging.getLogger(__name__)
GRPC_PORT = 50051


def create_initial_terms() -> Dict[str, glossary_pb2.Term]:
    return {
        "fps": glossary_pb2.Term(
            title="fps",
            definition="Количество сменяемых на интерфейсе кадров за одну секунду.",
            source_link="https://developer.mozilla.org/ru/docs/Glossary/FPS",
        ),
        "fcp": glossary_pb2.Term(
            title="fcp",
            definition=(
                "Время, за которое пользователь увидит какое-то содержимое "
                "веб-страницы, например, текст или картинку."
            ),
            source_link="https://developer.mozilla.org/ru/docs/Glossary/First_contentful_paint",
        ),
        "fid": glossary_pb2.Term(
            title="fid",
            definition="Время ожидания до первого взаимодействия с контентом.",
            source_link="https://habr.com/ru/companies/timeweb/articles/714280/",
        ),
        "tbt": glossary_pb2.Term(
            title="tbt",
            definition=(
                "Общее количество времени, когда основной поток заблокирован "
                "достаточно долго, чтобы реагировать на взаимодействия пользователя."
            ),
            source_link="https://habr.com/ru/companies/domclick/articles/549098/",
        ),
        "cls": glossary_pb2.Term(
            title="cls",
            definition=(
                "Какое количество содержимого во viewport двигалось "
                "во время загрузки страницы."
            ),
            source_link="https://habr.com/ru/companies/domclick/articles/549098/",
        ),
    }


class GlossaryService(glossary_pb2_grpc.GlossaryServiceServicer):
    def __init__(self) -> None:
        self.terms_by_keyword: Dict[str, glossary_pb2.Term] = create_initial_terms()

    def _set_not_found(self, context: grpc.ServicerContext, keyword: str) -> None:
        context.set_code(grpc.StatusCode.NOT_FOUND)
        context.set_details(f"Термин '{keyword}' не найден")

    def _set_already_exists(self, context: grpc.ServicerContext, keyword: str) -> None:
        context.set_code(grpc.StatusCode.ALREADY_EXISTS)
        context.set_details(f"Термин '{keyword}' уже существует")

    def GetAllTerms(
        self,
        request: glossary_pb2.GetAllTermsRequest,
        context: grpc.ServicerContext,
    ) -> glossary_pb2.GetAllTermsResponse:
        return glossary_pb2.GetAllTermsResponse(terms=self.terms_by_keyword)

    def GetTerm(
        self,
        request: glossary_pb2.GetTermRequest,
        context: grpc.ServicerContext,
    ) -> glossary_pb2.TermResponse:
        keyword = request.keyword

        term = self.terms_by_keyword.get(keyword)
        if term is None:
            self._set_not_found(context, keyword)
            return glossary_pb2.TermResponse()

        return glossary_pb2.TermResponse(term=term)

    def CreateTerm(
        self,
        request: glossary_pb2.CreateTermRequest,
        context: grpc.ServicerContext,
    ) -> glossary_pb2.TermResponse:
        keyword = request.keyword

        if keyword in self.terms_by_keyword:
            self._set_already_exists(context, keyword)
            return glossary_pb2.TermResponse()

        self.terms_by_keyword[keyword] = request.term
        LOGGER.info("Создан термин: %s", keyword)

        return glossary_pb2.TermResponse(term=request.term)

    def UpdateTerm(
        self,
        request: glossary_pb2.UpdateTermRequest,
        context: grpc.ServicerContext,
    ) -> glossary_pb2.TermResponse:
        keyword = request.keyword

        term = self.terms_by_keyword.get(keyword)
        if term is None:
            self._set_not_found(context, keyword)
            return glossary_pb2.TermResponse()

        if request.definition:
            term.definition = request.definition
        if request.source_link:
            term.source_link = request.source_link

        LOGGER.info("Обновлен термин: %s", keyword)
        return glossary_pb2.TermResponse(term=term)

    def DeleteTerm(
        self,
        request: glossary_pb2.DeleteTermRequest,
        context: grpc.ServicerContext,
    ) -> glossary_pb2.TermResponse:
        keyword = request.keyword

        term = self.terms_by_keyword.pop(keyword, None)
        if term is None:
            self._set_not_found(context, keyword)
            return glossary_pb2.TermResponse()

        LOGGER.info("Удален термин: %s", keyword)
        return glossary_pb2.TermResponse(term=term)


def serve() -> None:
    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=10)
    )

    glossary_pb2_grpc.add_GlossaryServiceServicer_to_server(
        GlossaryService(),
        server,
    )

    server.add_insecure_port(f"[::]:{GRPC_PORT}")
    server.start()

    LOGGER.info("Glossary gRPC server started on port %s", GRPC_PORT)
    server.wait_for_termination()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    serve()
