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
# package org.allbinary.direction

from __future__ import absolute_import, division, print_function, unicode_literals



class Direction(object):
    directionArray = [None] * (13)

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "otherName" not in vars(self): self.otherName = None
        if "value" not in vars(self): self.value = 0
        if "frameFactor" not in vars(self): self.frameFactor = 0
    

    def __init__(self, name, otherName, value, frameFactor):
        Direction._init_fields(self)
        self.name = name
        self.otherName = otherName
        self.value = value
        self.frameFactor = frameFactor
        Direction.directionArray[value] = self
    

    @staticmethod
    def getInstance(direction):
        return Direction.directionArray[direction]
    

    def getValue(self):
        return self.value
    

    def getFrameFactor(self):
        return self.frameFactor
    

    def getOtherName(self):
        return self.otherName
    

    def getName(self):
        return self.name
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("Direction: ")
        stringBuffer.append(self.getName())
        stringBuffer.append(" Or: ")
        stringBuffer.append(self.getOtherName())
        stringBuffer.append(" Value: ")
        stringBuffer.appendint(self.value)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker


