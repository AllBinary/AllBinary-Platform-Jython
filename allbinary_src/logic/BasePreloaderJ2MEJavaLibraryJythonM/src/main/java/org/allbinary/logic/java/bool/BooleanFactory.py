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
# package org.allbinary.logic.java.bool

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class BooleanFactory(object):
    instance = None

    def _init_fields(self):
        self.TRUE = True
        self.FALSE = False
        self.TRUE_STRING = unicode(self.TRUE)
        self.FALSE_STRING = unicode(self.FALSE)
        self.YES = "yes"
        self.NO = "no"

    def __init__(self):
        BooleanFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return BooleanFactory.instance
    

    def toStringb(self, bool):
        if bool:
            return self.TRUE_STRING
        else:
            return self.FALSE_STRING


def _BooleanFactory_instance():
    return BooleanFactory()

lazy_static(BooleanFactory, "instance", _BooleanFactory_instance)

