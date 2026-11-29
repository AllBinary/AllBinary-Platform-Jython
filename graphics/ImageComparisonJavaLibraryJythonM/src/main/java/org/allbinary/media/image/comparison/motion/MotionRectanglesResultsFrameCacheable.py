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
# package org.allbinary.media.image.comparison.motion

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.logic.util.cache.CacheableInterface import CacheableInterface


class MotionRectanglesResultsFrameCacheable(CacheableInterface):

    def _init_fields(self):
        if "motionRectangles" not in vars(self): self.motionRectangles = None
        if "frame" not in vars(self): self.frame = None
    

    def __init__(self, motionRectangles, frame):
        MotionRectanglesResultsFrameCacheable._init_fields(self)
        self.frame = frame
        self.setMotionRectangles(motionRectangles)
    

    def getKey(self):
        return self.frame
    

    def getMotionRectangles(self):
        return self.motionRectangles
    

    def setMotionRectangles(self, motionRectangles):
        self.motionRectangles = motionRectangles
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self)))
        stringBuffer.append(" Frame: ")
        stringBuffer.append(unicode(self.getKey()))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker


