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
# package org.allbinary.graphics.form

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.graphics.form.ItemPaintable import ItemPaintable


@java_inherited_overloads
class ItemPaintableFactory(ItemPaintable):
    instance = None

    def __init__(self):
        super(ItemPaintableFactory, self).__init__()
    

    @staticmethod
    def getInstance():
        return ItemPaintableFactory.instance
    

    # throws Exception
    def getInstanceItemPaintable(self, paintableForm):
        return ItemPaintableFactory.instance


def _ItemPaintableFactory_instance():
    return ItemPaintableFactory()

lazy_static(ItemPaintableFactory, "instance", _ItemPaintableFactory_instance)

