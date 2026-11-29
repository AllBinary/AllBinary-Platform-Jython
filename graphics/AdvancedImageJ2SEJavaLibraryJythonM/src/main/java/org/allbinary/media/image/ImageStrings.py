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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageStrings(object):
    instance = None

    def _init_fields(self):
        self.PNG = "PNG"
        self.PNG_EXTENSION = ".png"

    def __init__(self):
        ImageStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ImageStrings.instance


def _ImageStrings_instance():
    return ImageStrings()

lazy_static(ImageStrings, "instance", _ImageStrings_instance)

