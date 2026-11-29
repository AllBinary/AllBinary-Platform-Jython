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



class Rectangle(object):

    def _init_fields(self):
        if "point" not in vars(self): self.point = None
        if "width" not in vars(self): self.width = 0
        if "height" not in vars(self): self.height = 0
    

    def __init__(self, point, width, height):
        Rectangle._init_fields(self)
        self.point = point
        self.width = width
        self.height = height
    

    def getPoint(self):
        return self.point
    

    def setPoint(self, point):
        self.point = point
    

    def getMaxX(self):
        return self.point.getX() + self.width
    

    def getMaxY(self):
        return self.point.getY() + self.height
    

    def getWidth(self):
        return self.width
    

    def setWidth(self, width):
        self.width = width
    

    def getHeight(self):
        return self.height
    

    def setHeight(self, height):
        self.height = height
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        stringBuffer.append(unicode(self.getPoint()))
        stringBuffer.append(CommonSeps.getInstance().SPACE)
        stringBuffer.append(CommonLabels.getInstance().WIDTH_LABEL)
        stringBuffer.appendint(self.getWidth())
        stringBuffer.append(CommonSeps.getInstance().SPACE)
        stringBuffer.append(CommonLabels.getInstance().HEIGHT_LABEL)
        stringBuffer.appendint(self.getHeight())
        stringBuffer.append(" MaxX: ")
        stringBuffer.appendint(self.getMaxX())
        stringBuffer.append(" MaxY: ")
        stringBuffer.appendint(self.getMaxY())
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps


