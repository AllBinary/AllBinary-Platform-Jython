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
# package javax.microedition.lcdui

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


#PlatformNullImageJavaLibrary
class PlatformImage(object):
    

    @java_hints(graphicsSurface2="object")
    def getImage(self, graphicsSurface2):
        from ab.javax.microedition.lcdui.NullImage import NullImage
        return NullImage.NULL_IMAGE
    

    @java_hints(graphicsSurface2="object", width="int")
    def getSurfaceWidth(self, graphicsSurface2, width):
        return width
    

    @java_hints(graphicsSurface2="object", height="int")
    def getSurfaceHeight(self, graphicsSurface2, height):
        return height
    

    @java_hints(image="Image", width="int")
    def getWidth(self, image, width):
        return width
    

    @java_hints(image="Image", height="int")
    def getHeight(self, image, height):
        return height
    

    @java_hints(graphicsSurface="object", width="int", height="int", image="Image")
    def getGraphics(self, graphicsSurface, width, height, image):
        raise RuntimeError()
    

    @java_hints(image="Image", x="int", y="int", anchor="int", g2="Graphics", g="object")
    def drawImage(self, image, x, y, anchor, g2, g):
        pass
    

    @java_hints(image="Image", x_src="int", y_src="int", width="int", height="int", transform="int", x_dst="int", y_dst="int", anchor="int", g="Graphics")
    def drawRegion(self, image, x_src, y_src, width, height, transform, x_dst, y_dst, anchor, g):
        pass
    

    @java_hints(argb="list[int]", offset="int", scanlength="int", x="int", y="int", width="int", height="int", image="Image")
    def getRGB(self, argb, offset, scanlength, x, y, width, height, image):
        pass
    

    @java_hints(argb="list[int]", offset="int", scanlength="int", x="int", y="int", width="int", height="int", image="Image")
    def setRGB(self, argb, offset, scanlength, x, y, width, height, image):
        pass
    

    @java_hints(image="Image")
    def getData(self, image):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        return NullUtil.getInstance().NULL_INT_ARRAY
# from org.allbinary.logic.NullUtil import NullUtil


