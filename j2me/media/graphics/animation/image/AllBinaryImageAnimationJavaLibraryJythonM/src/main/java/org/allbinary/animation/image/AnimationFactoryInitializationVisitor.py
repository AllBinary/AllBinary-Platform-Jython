# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.animation.image

from __future__ import absolute_import, division, print_function, unicode_literals



class AnimationFactoryInitializationVisitor(object):

    def _init_fields(self):
        if "width" not in vars(self): self.width = 0
        if "height" not in vars(self): self.height = 0
        if "dx" not in vars(self): self.dx = 0
        if "dy" not in vars(self): self.dy = 0
        if "originalDx" not in vars(self): self.originalDx = 0
        if "originalDy" not in vars(self): self.originalDy = 0

    def __init__(self):
        AnimationFactoryInitializationVisitor._init_fields(self)
    

    def visit(self):
        pass
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.math.PositionStrings import PositionStrings
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        commonSeps = CommonSeps.getInstance()
        commonLabels = CommonLabels.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append(PositionStrings.getInstance().DX_LABEL).appendfloat(float(self.dx))
        stringBuffer.append(PositionStrings.getInstance().DY_LABEL).appendfloat(float(self.dy))
        stringBuffer.append(commonLabels.WIDTH_LABEL)
        stringBuffer.appendint(self.width)
        stringBuffer.append(commonSeps.SPACE)
        stringBuffer.append(commonLabels.HEIGHT_LABEL)
        stringBuffer.appendint(self.height)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.math.PositionStrings import PositionStrings
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps


