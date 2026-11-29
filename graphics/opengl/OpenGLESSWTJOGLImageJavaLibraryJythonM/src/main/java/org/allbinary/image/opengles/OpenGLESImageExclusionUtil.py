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
# package org.allbinary.image.opengles

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLESImageExclusionUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.EXCLUSION = "font"
        self.list_ = BasicArrayListD()
    

    @staticmethod
    def getInstance():
        return OpenGLESImageExclusionUtil.instance
    

    def __init__(self):
        OpenGLESImageExclusionUtil._init_fields(self)
    

    def isCustomScaling(self, image):
        from ab.javax.microedition.lcdui.Image import Image
        imageName = image.getName()
        isNormalScaling = self.list_.size() == 0 or imageName.startswith(self.EXCLUSION)
        if isNormalScaling:
            return False
        else:
            size = self.list_.size()
            name = None
            for index in range(0, size):
                name = self.list_.get(index)
                if imageName.startswith(name):
                    isNormalScaling = True
        if isNormalScaling:
            return False
        else:
            return True
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _OpenGLESImageExclusionUtil_instance():
    return OpenGLESImageExclusionUtil()

lazy_static(OpenGLESImageExclusionUtil, "instance", _OpenGLESImageExclusionUtil_instance)

