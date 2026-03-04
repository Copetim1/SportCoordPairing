class Team:
  def __init__(self, sport, capacity):
    self._members = []
    self._sport = sport
    self._captain = ""
    self._capacity = capacity

  def add_member(self, player):

    if player in self._members:
      print("Player already in team")


    elif self._capacity > len(self._members):
      self._members.append(player)


    else:
      print("Team is full")


  def remove_member(self, player):
    if player not in self._members:
      print("Player not found")

    else:
      self._members.remove(player)

  def set_captain(self, player):
    if player not in self._members:
      print("Player not found")

    else:
      self._captain = player

  @property
  def members(self):
    return self._members

  @property
  def sport(self):
    return self._sport

  @property
  def captain(self):
    return self._captain

  @property
  def capacity(self):
    return self._capacity