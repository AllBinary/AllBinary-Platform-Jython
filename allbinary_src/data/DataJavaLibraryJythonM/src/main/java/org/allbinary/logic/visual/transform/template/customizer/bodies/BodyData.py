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
# package org.allbinary.logic.visual.transform.template.customizer.bodies

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class BodyData(object):
    instance = None

    def _init_fields(self):
        self.NAME = "BODY_NAME"
        self.VIEWNAMEKEY = "Body"
        self.MIN = 0
    

    def __init__(self):
        BodyData._init_fields(self)
    

    @staticmethod
    def getInstance():
        return BodyData.instance


def _BodyData_instance():
    return BodyData()

lazy_static(BodyData, "instance", _BodyData_instance)

