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
# package org.allbinary.view

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.view.ViewPosition import ViewPosition


@java_inherited_overloads
class StaticViewPosition(ViewPosition):
    

    def __init__(self, x, y, z):
        super(StaticViewPosition, self).__init__(x, y, z)
    

    def getX(self):
        return self.getRawX()
    

    def getY(self):
        return self.getRawY()
    

    def getZ(self):
        return self.getRawZ()


