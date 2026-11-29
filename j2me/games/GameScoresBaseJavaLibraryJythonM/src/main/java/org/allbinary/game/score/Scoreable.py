# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.game.score

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.score.ScoreableInterface import ScoreableInterface


class Scoreable(ScoreableInterface):
    ID = None

    def _init_fields(self):
        if "points" not in vars(self): self.points = 0
    

    def __init__(self, points):
        Scoreable._init_fields(self)
        self.points = points
    

    def addPoints(self, points):
        self.points += points
    

    def removePoints(self, points):
        self.points -= points
    

    def setPoints(self, points):
        self.points = points
    

    def getPoints(self):
        return self.points
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory


def _Scoreable_ID():
    from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
    return SmallIntegerSingletonFactory.getInstance().getAt(3)

lazy_static(Scoreable, "ID", _Scoreable_ID)

