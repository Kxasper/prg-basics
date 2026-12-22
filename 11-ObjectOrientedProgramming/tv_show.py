# tv_show.py file
# main program
import tv

def main():
   runda=tv.TV()
   runda.show_status()
   runda.turn_on()
   runda.show_status()
   runda.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery"])
   runda.show_channels()
   runda.show_status()
   runda.increase_volume()
   runda.turn_off()
   runda.show_status()


if __name__ == "__main__":
   main() 