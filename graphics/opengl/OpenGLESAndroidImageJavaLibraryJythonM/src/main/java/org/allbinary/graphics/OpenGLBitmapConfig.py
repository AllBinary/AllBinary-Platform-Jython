# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2026 AllBinary 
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
# package org.allbinary.graphics

from __future__ import absolute_import, division, print_function, unicode_literals



class OpenGLBitmapConfig(object):

    def _init_fields(self):
        if "bitmapConfig" not in vars(self): self.bitmapConfig = None
    

    def __init__(self, bitmapConfig):
        from ab.android.graphics.Bitmap import Bitmap
        OpenGLBitmapConfig._init_fields(self)
        self.bitmapConfig = bitmapConfig
# from android.graphics.Bitmap import Bitmap


