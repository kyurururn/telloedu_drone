from TelloDrone_Lib import TelloDrone

drone = TelloDrone("192.168.10.1",
                    8889,
                    send_regu=True,
                    capture_setting=False,
                    take_movie=False)
answer = True

while answer:
    msg = input()
    answer = drone.send_command(msg)