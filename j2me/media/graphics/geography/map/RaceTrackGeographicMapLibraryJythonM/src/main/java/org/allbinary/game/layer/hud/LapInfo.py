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
# package org.allbinary.game.layer.hud

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LapInfo(object):
    NULL_LAP_INFO = None

    def _init_fields(self):
        if "numberOfLaps" not in vars(self): self.numberOfLaps = 0
        if "totalLaps" not in vars(self): self.totalLaps = 0
    

    def __init__(self, totalLaps):
        LapInfo._init_fields(self)
        self.totalLaps = totalLaps
        self.numberOfLaps = 1
    

    def add(self):
        self.numberOfLaps += 1
    

    def getCurrentLap(self):
        return self.numberOfLaps
    

    def getTotalLaps(self):
        return self.totalLaps
    

    def isDone(self):
        if self.numberOfLaps >= self.totalLaps:
            return True
        return False
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("isDone: ")
        stringBuffer.appendboolean(java_predicate(self, "isDone"))
        stringBuffer.append(" CurrentLap: ")
        stringBuffer.appendint(self.getCurrentLap())
        stringBuffer.append(" Total Laps: ")
        stringBuffer.appendint(self.getTotalLaps())
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker


def _LapInfo_NULL_LAP_INFO():
    return LapInfo(-1)

lazy_static(LapInfo, "NULL_LAP_INFO", _LapInfo_NULL_LAP_INFO)

