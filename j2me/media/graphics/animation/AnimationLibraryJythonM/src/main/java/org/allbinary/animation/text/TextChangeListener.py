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
# package org.allbinary.animation.text

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class TextChangeListener(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return TextChangeListener.instance
    

    def onMeasure(self):
        pass


def _TextChangeListener_instance():
    return TextChangeListener()

lazy_static(TextChangeListener, "instance", _TextChangeListener_instance)

