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



#PlatformNullImageJavaLibrary
class PlatformImage(object):
    

    def getImage(self, graphicsSurface2):
        from ab.javax.microedition.lcdui.NullImage import NullImage
        return NullImage.NULL_IMAGE
    

    def getSurfaceWidth(self, graphicsSurface2, width):
        return width
    

    def getSurfaceHeight(self, graphicsSurface2, height):
        return height
    

    def getWidth(self, image, width):
        return width
    

    def getHeight(self, image, height):
        return height
    

    def getGraphics(self, graphicsSurface, width, height, image):
        raise RuntimeError()
    

    def drawImage(self, image, x, y, anchor, g2, g):
        pass
    

    def drawRegion(self, image, x_src, y_src, width, height, transform, x_dst, y_dst, anchor, g):
        pass
    

    def getRGB(self, argb, offset, scanlength, x, y, width, height, image):
        pass
    

    def setRGB(self, argb, offset, scanlength, x, y, width, height, image):
        pass
    

    def getData(self, image):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        return NullUtil.getInstance().NULL_INT_ARRAY
# from org.allbinary.logic.NullUtil import NullUtil


