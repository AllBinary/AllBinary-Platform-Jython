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
# package org.allbinary.logic.io

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.io.Closeable import Closeable


class NullCloseable(Closeable):
    NULL_CLOSEABLE = None
    

    # throws IOException
    def close(self):
        pass
# from java.io.IOException import IOException


def _NullCloseable_NULL_CLOSEABLE():
    return NullCloseable()

lazy_static(NullCloseable, "NULL_CLOSEABLE", _NullCloseable_NULL_CLOSEABLE)

