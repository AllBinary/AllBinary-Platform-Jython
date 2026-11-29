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
# package org.allbinary.logic.visual.dhtml.html

from __future__ import absolute_import, division, print_function, unicode_literals



class HtmlTags(object):

    def _init_fields(self):
        if "htmlTagVector" not in vars(self): self.htmlTagVector = None
    

    def __init__(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        HtmlTags._init_fields(self)
        self.htmlTagVector = BasicArrayListD()
    

    def get(self, index):
        return self.htmlTagVector.get(index)
    

    def add(self, htmlTag):
        self.htmlTagVector.add(htmlTag)
    

    def size(self):
        return self.htmlTagVector.size()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil


