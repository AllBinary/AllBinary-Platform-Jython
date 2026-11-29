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
# package org.allbinary.media

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class ScaleProperties(object):
    instance = None

    def _init_fields(self):
        if "scaleX" not in vars(self): self.scaleX = 0.0
        if "scaleY" not in vars(self): self.scaleY = 0.0
        if "scaleWidth" not in vars(self): self.scaleWidth = 0
        if "scaleHeight" not in vars(self): self.scaleHeight = 0
        if "shouldScale" not in vars(self): self.shouldScale = False

    def __init__(self):
        ScaleProperties._init_fields(self)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        return unicode(StringMaker().append(CommonLabels.getInstance().COLON_SEP).appendboolean(self.shouldScale).append("scaleX: ").appendfloat(self.scaleX).append("scaleY: ").appendfloat(self.scaleY).append("scaleWidth: ").appendint(self.scaleWidth).append("scaleHeight: ").appendint(self.scaleHeight))

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels


def _ScaleProperties_instance():
    return ScaleProperties()

lazy_static(ScaleProperties, "instance", _ScaleProperties_instance)

