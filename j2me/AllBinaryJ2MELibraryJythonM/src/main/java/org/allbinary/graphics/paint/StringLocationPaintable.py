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
# package org.allbinary.graphics.paint

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.graphics.paint.LocationPaintable import LocationPaintable


@java_inherited_overloads
class StringLocationPaintable(LocationPaintable):
    def _java_defaults(self):
        vars(self).setdefault("value", None)

    def _init_fields(self):
        if "value" not in vars(self): self.value = None
    

    def __init__(self, value):
        StringLocationPaintable._java_defaults(self)
        super(StringLocationPaintable, self).__init__()
        StringLocationPaintable._init_fields(self)
        self.value = value
    

    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        graphics.drawString(self.value, x, y, 0)
# from javax.microedition.lcdui.Graphics import Graphics


