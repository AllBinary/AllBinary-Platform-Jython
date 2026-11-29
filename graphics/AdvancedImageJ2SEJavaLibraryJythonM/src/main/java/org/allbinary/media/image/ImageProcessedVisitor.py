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
# package org.allbinary.media.image

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.media.image.ImageProcessorInputCompositeInterface import ImageProcessorInputCompositeInterface


# Java interface
@java_inherited_overloads
class ImageProcessedVisitor(ImageProcessorInputCompositeInterface):
    

    # throws IOException
    def visit(self, generatedBufferedImage, nameEnding, index):
        raise NotImplementedError()
# from java.awt.image.BufferedImage import BufferedImage
# from java.io.IOException import IOException


