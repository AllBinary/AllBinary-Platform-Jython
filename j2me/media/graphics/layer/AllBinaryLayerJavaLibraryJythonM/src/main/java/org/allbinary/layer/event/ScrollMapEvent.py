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
# package org.allbinary.layer.event

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class ScrollMapEvent(AllBinaryEventObject):
    def _java_defaults(self):
        vars(self).setdefault("dx", 0)
        vars(self).setdefault("dy", 0)

    def _init_fields(self):
        if "dx" not in vars(self): self.dx = 0
        if "dy" not in vars(self): self.dy = 0
    

    def __init__(self, anyType):
        ScrollMapEvent._java_defaults(self)
        super(ScrollMapEvent, self).__init__(anyType)
        ScrollMapEvent._init_fields(self)
    

    def setDx(self, dx):
        self.dx = dx
    

    def getDx(self):
        return self.dx
    

    def setDy(self, dy):
        self.dy = dy
    

    def getDy(self):
        return self.dy
    

    def setDxDy(self, dx, dy):
        self.dx = dx
        self.dy = dy


