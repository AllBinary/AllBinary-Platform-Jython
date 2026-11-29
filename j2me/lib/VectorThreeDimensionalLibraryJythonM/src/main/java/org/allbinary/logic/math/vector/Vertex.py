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
# package org.allbinary.logic.math.vector

from __future__ import absolute_import, division, print_function, unicode_literals



class Vertex(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        self.x = BasicDecimal(0)
        self.y = BasicDecimal(0)
        self.z = BasicDecimal(0)
    

    def __init__(self):
        Vertex._init_fields(self)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.math.PositionStrings import PositionStrings
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        positionStrings = PositionStrings.getInstance()
        stringBuffer.append(positionStrings.X_LABEL)
        stringBuffer.append(unicode(self.x))
        stringBuffer.append(CommonSeps.getInstance().SPACE)
        stringBuffer.append(positionStrings.Y_LABEL)
        stringBuffer.append(unicode(self.y))
        stringBuffer.append(CommonSeps.getInstance().SPACE)
        stringBuffer.append(positionStrings.Z_LABEL)
        stringBuffer.append(unicode(self.z))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.math.PositionStrings import PositionStrings
# from org.allbinary.string.CommonSeps import CommonSeps


