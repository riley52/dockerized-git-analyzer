import grpc
import sys

# Import the generated protobuf and gRPC stub files
import math_pb2
import math_pb2_grpc

def run():
    if len(sys.argv) < 2:
        print("Usage: python mult.py <num1> [num2 ...]")
        sys.exit(1)

    numbers = []
    try:
        for arg in sys.argv[1:]:
            numbers.append(int(arg))
    except ValueError:
        print("Error: All arguments must be integers.")
        sys.exit(1)

    # Establish a gRPC channel to the server
    # Assuming the server is running on localhost:5440
    with grpc.insecure_channel('localhost:5440') as channel:
        # Create a stub (client)
        stub = math_pb2_grpc.CalcStub(channel)

        # Create a request message
        request = math_pb2.MultRequest(numbers=numbers)

        try:
            # Call the Mult RPC method
            response = stub.Mult(request)
            print(f"Multiply({', '.join(map(str, numbers))}) = {response.result}")
        except grpc.RpcError as e:
            print(f"RPC failed: {e.code()} - {e.details()}")

if __name__ == '__main__':
    run()
