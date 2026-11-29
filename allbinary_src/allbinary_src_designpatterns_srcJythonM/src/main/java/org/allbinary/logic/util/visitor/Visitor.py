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
# package org.allbinary.logic.util.visitor

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.util.visitor.VisitorInterface import VisitorInterface


class Visitor(VisitorInterface):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        self.nullUtil = NullUtil.getInstance()

    def __init__(self):
        Visitor._init_fields(self)
    

    def visit(self, anyType):
        return self.nullUtil.NULL_OBJECT
    

    @staticmethod
    def getInstance():
        return Visitor.instance
# from org.allbinary.logic.NullUtil import NullUtil


def _Visitor_instance():
    return Visitor()

lazy_static(Visitor, "instance", _Visitor_instance)

