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
# package org.allbinary.animation.image

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AlphaBaseProcessor(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return AlphaBaseProcessor.instance
    

    def setAlpha(self, imageModifierUtil, originalImage, imageToShow, alpha):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.media.image.ImageModifierUtil import ImageModifierUtil
        pass
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.media.image.ImageModifierUtil import ImageModifierUtil


def _AlphaBaseProcessor_instance():
    return AlphaBaseProcessor()

lazy_static(AlphaBaseProcessor, "instance", _AlphaBaseProcessor_instance)

