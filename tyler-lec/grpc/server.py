import grpc
from concurrent import futures
import math_pb2
import math_pb2_grpc

class CalcServicer(math_pb2_grpc.CalcServicer):
    def Mult(self, request, context):
        result = 1
        for num in request.numbers:
            result *= num
        return math_pb2.ResultResponse(result=result)

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=1))
    math_pb2_grpc.add_CalcServicer_to_server(CalcServicer(), server)
    server.add_insecure_port('0.0.0.0:5440')
    server.start()
    print("Server started on 0.0.0.0:5440")
    server.wait_for_termination()

if __name__ == '__main__':
    serve()
