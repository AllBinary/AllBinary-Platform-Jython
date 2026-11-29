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


class ThemesData(object):
    instance = None

    def _init_fields(self):
        self.NAME = "THEMES_NAME"
    

    @staticmethod
    def getInstance():
        return ThemesData.instance
    

    def __init__(self):
        ThemesData._init_fields(self)


def _ThemesData_instance():
    return ThemesData()

lazy_static(ThemesData, "instance", _ThemesData_instance)

