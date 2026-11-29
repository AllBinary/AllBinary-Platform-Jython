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
# package org.allbinary.input.automation.module.generic.constraints

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.input.automation.module.ImageComparatorConstraints import ImageComparatorConstraints


@java_inherited_overloads
class NoImageComparatorConstraints(ImageComparatorConstraints):
    

    def __init__(self):
        super(NoImageComparatorConstraints, self).__init__(1)
        self.setMaxNonMatchingPixelDeltas(2147483647)
    

    def isColorAllowed(self, frame, point, color):
        from ab.org.allbinary.graphics.GPoint import GPoint
        return True
    

    def isImageValid(self, bufferedImage):
        return True
# from java.awt.Color import Color
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.graphics.GPoint import GPoint


