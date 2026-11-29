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
# package org.allbinary.android.view

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class BaseViewWrapper(object):
    NULL_VIEW_WRAPPER = None
    

    def invalidate(self):
        pass
    

    def postInvalidate(self):
        pass


def _BaseViewWrapper_NULL_VIEW_WRAPPER():
    return BaseViewWrapper()

lazy_static(BaseViewWrapper, "NULL_VIEW_WRAPPER", _BaseViewWrapper_NULL_VIEW_WRAPPER)

