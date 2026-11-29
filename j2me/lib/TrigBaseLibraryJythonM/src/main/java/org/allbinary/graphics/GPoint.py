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
# package org.allbinary.graphics

from __future__ import absolute_import, division, print_function, unicode_literals



class GPoint(object):
    POINT_LABEL = "Point: "

    def _init_fields(self):
        if "x" not in vars(self): self.x = 0
        if "y" not in vars(self): self.y = 0
        if "z" not in vars(self): self.z = 0
    

    @staticmethod
    def getInstance(point):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return GPoint(point.getX(), point.getY(), point.getZ())
    

    def __init__(self, x, y, z):
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        GPoint._init_fields(self)
        self.x = x
        self.y = y
        self.z = z
    

    def getX(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.x
    

    def getY(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.y
    

    def getZ(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.z
    

    def getRawX(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.x
    

    def getRawY(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.y
    

    def getRawZ(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.z
    

    def toString(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return GPoint.toStringStatic(self.getX(), self.getY(), self.getZ())

    def __str__(self):
        return self.toString()
    

    @staticmethod
    def toStringStatic(x, y, z):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.math.PositionStrings import PositionStrings
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        positionStrings = PositionStrings.getInstance()
        stringBuffer.append(GPoint.POINT_LABEL)
        stringBuffer.append(positionStrings.X_LABEL)
        stringBuffer.appendint(x)
        stringBuffer.append(CommonSeps.getInstance().SPACE)
        stringBuffer.append(positionStrings.Y_LABEL)
        stringBuffer.appendint(y)
        stringBuffer.append(CommonSeps.getInstance().SPACE)
        stringBuffer.append(positionStrings.Z_LABEL)
        stringBuffer.appendint(z)
        return unicode(stringBuffer)
# from jsinterop.annotations.JsType import JsType
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.math.PositionStrings import PositionStrings
# from org.allbinary.string.CommonSeps import CommonSeps


