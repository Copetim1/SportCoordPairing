import pandas as pd
class Player:
  def __init__(self, name, phone, email, ufid, gender, req_tm, discord, sport, reccomp, captain):
    self._name = name
    self._phone = phone
    self._email = email
    self._ufid = ufid
    self._gender = gender
    self._discord = discord
    self._req_tm = req_tm
    self._sport = sport
    self._captain = captain
    self._reccomp = reccomp
    self._teammates = []

  @property
  def sport(self):
    return self._sport

  @property
  def gender(self):
    return self._gender

  @property
  def teammates(self):
    return self._teammates

  @property
  def player_info(self):
    return self._name, self._phone, self._email, self._ufid, self._gender,self._discord, self._req_tm, self._sport, self._captain, self._reccomp

  def add_teammate(self, teammate):
    self._teammates.append(teammate)

  def remove_teammate(self, teammate):
    self._teammates.remove(teammate)