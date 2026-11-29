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


class ScaleBaseProcessor(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ScaleBaseProcessor.instance
    

    def update(self, originalImage, originalImageArray, imageToShowArray, index, scaleX, scaleY, maxScaleX, maxScaleY):
        from ab.javax.microedition.lcdui.Image import Image
        pass
# from javax.microedition.lcdui.Image import Image


def _ScaleBaseProcessor_instance():
    return ScaleBaseProcessor()

lazy_static(ScaleBaseProcessor, "instance", _ScaleBaseProcessor_instance)

