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


class AbIOSystem(object):
    instance = None

    def _init_fields(self):
        self.type_ = "java.io"

    def __init__(self):
        AbIOSystem._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AbIOSystem.instance
    

    def getType(self):
        return self.type_
    

    def isType(self, type_):
        if ((self.type_ > type_) - (self.type_ < type_)) == 0:
            return True
        else:
            return False


def _AbIOSystem_instance():
    return AbIOSystem()

lazy_static(AbIOSystem, "instance", _AbIOSystem_instance)

