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
# package org.allbinary.logic.math

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class Orientation(object):
    NONE = None
    SINGLETON = None

    def _init_fields(self):
        self.yaw = BasicDecimal(0)
        self.pitch = BasicDecimal(0)
        self.roll = BasicDecimal(0)
    

    @staticmethod
    def getInstance(yaw, pitch, roll):
        Orientation.SINGLETON.yaw.setint(yaw)
        Orientation.SINGLETON.pitch.setint(pitch)
        Orientation.SINGLETON.roll.setint(roll)
        return Orientation.SINGLETON
    

    def __init__(self, yaw, pitch, roll):
        Orientation._init_fields(self)
        self.yaw.setint(yaw)
        self.pitch.setint(pitch)
        self.roll.setint(roll)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("Y: ")
        stringBuffer.append(unicode(self.yaw))
        stringBuffer.append(" P: ")
        stringBuffer.append(unicode(self.pitch))
        stringBuffer.append(" R: ")
        stringBuffer.append(unicode(self.roll))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker
from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal


def _Orientation_NONE():
    return Orientation(0, 0, 0)

lazy_static(Orientation, "NONE", _Orientation_NONE)

def _Orientation_SINGLETON():
    return Orientation(0, 0, 0)

lazy_static(Orientation, "SINGLETON", _Orientation_SINGLETON)

