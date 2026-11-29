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
# package org.allbinary.graphics.form.item.validation

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.util.visitor.Visitor import Visitor


@java_inherited_overloads
class AllCommandsVisitor(Visitor):
    

    def __init__(self):
        super(AllCommandsVisitor, self).__init__()
    

    def visit(self, anyType):
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        return BooleanFactory.getInstance().TRUE
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory


