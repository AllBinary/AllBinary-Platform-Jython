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
# package org.allbinary.logic.io

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class InputTypeData(object):
    instance = None

    def _init_fields(self):
        self.NAME = "INPUT_TYPE_NAME"
    

    @staticmethod
    def getInstance():
        return InputTypeData.instance
    

    def __init__(self):
        InputTypeData._init_fields(self)


def _InputTypeData_instance():
    return InputTypeData()

lazy_static(InputTypeData, "instance", _InputTypeData_instance)

