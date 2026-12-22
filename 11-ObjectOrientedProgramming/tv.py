# tv.py file
# class definition
class TV:
   def __init__(self):
      self.is_on = False
      self.channel_no=1
      self.channels=[]
      self.voulme=0
   def turn_off(self):
      self.is_on=False
   def turn_on(self):
      self.is_on=True
   def set_channel(self, new_channel_no):
      self.channel_no=new_channel_no   
   def set_channels(self,  channel_list):
      self.channels=channel_list
   def increase_volume(self):
      if self.voulme<10:
         self.voulme+=1
   def decrease_volume(self):
         if self.voulme>0:
            self.voulme-=1
   def show_channels(self):
      for i,channel in enumerate(self.channels, start=1):
         print(f"{i}. {channel}")
   def show_status(self):
      if self.is_on:
         if 1<=self.channel_no <=len(self.channels):
            channel_name=self.channels[self.channel_no -1]               
            print(f"TV is on, channel {self.channel_no} ({channel_name}), volume: {self.voulme}")
         else:
            print(f"TV is on, channel {self.channel_no}, volume: {self.voulme}")
      else:
         print("TV is off")