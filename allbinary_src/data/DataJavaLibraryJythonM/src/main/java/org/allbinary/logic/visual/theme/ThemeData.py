# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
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
# package org.allbinary.logic.visual.theme

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class ThemeData(object):
    instance = None

    def _init_fields(self):
        self.NAME = "THEME_NAME"
        self.PATH = "THEME_PATH"
        self.PREVIEW_IMAGE_NAME = "THEME_PREVIEW_IMAGE_NAME"
        self.PREVIEW_IMAGE_PATH = "THEME_PREVIEW_IMAGE_PATH"
    

    @staticmethod
    def getInstance():
        return ThemeData.instance
    

    def __init__(self):
        ThemeData._init_fields(self)


def _ThemeData_instance():
    return ThemeData()

lazy_static(ThemeData, "instance", _ThemeData_instance)

