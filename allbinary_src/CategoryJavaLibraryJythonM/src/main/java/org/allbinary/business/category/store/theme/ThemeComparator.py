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
# package org.allbinary.business.category.store.theme

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.util.Comparator import Comparator


class ThemeComparator(Comparator):
    

    def __init__(self):
        pass
    

    def compare(self, anyType, object2):
        string = anyType
        string2 = object2
        return ((string > string2) - (string < string2))


