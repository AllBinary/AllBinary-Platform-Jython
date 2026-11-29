# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class NullImage(object):
    NULL_IMAGE_ARRAY = [None] * (0)
    NULL_IMAGE = None


def _NullImage_NULL_IMAGE():
    from ab.javax.microedition.lcdui.Image import Image
    return Image()

lazy_static(NullImage, "NULL_IMAGE", _NullImage_NULL_IMAGE)

