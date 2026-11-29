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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.javax.microedition.lcdui.PlatformImage import PlatformImage


#PlatformNullImageJavaLibrary
@java_inherited_overloads
class PostLoadPlatformImage(PlatformImage):
    instance = None

    def __init__(self):
        super(PostLoadPlatformImage, self).__init__()
    

    @staticmethod
    def getInstance():
        return PostLoadPlatformImage.instance


def _PostLoadPlatformImage_instance():
    return PostLoadPlatformImage()

lazy_static(PostLoadPlatformImage, "instance", _PostLoadPlatformImage_instance)

