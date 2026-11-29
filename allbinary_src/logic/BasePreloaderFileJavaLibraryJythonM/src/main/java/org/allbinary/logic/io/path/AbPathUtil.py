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
# package org.allbinary.logic.io.path

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AbPathUtil(object):
    instance = None

    def _init_fields(self):
        self.NO_ABPATH = AbPath.createAbPath()

    def __init__(self):
        AbPathUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AbPathUtil.instance
from ab.org.allbinary.logic.io.path.AbPath import AbPath


def _AbPathUtil_instance():
    return AbPathUtil()

lazy_static(AbPathUtil, "instance", _AbPathUtil_instance)

