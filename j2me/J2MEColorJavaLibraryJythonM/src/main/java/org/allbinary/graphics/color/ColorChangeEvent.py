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
# package org.allbinary.graphics.color

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class ColorChangeEvent(AllBinaryEventObject):
    def _java_defaults(self):
        vars(self).setdefault("basicColor", None)

    def _init_fields(self):
        self.basicColor = BasicColorFactory.getInstance().WHITE
    

    def __init__(self, anyType):
        ColorChangeEvent._java_defaults(self)
        super(ColorChangeEvent, self).__init__(anyType)
        ColorChangeEvent._init_fields(self)
    

    def setBasicColorP(self, basicColor):
        self.basicColor = basicColor
    

    def getBasicColorP(self):
        return self.basicColor
from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory


