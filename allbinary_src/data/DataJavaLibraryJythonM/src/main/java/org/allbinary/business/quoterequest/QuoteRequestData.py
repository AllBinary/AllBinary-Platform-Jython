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
# package org.allbinary.business.quoterequest

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class QuoteRequestData(object):
    instance = None

    def _init_fields(self):
        self.ID = "QUOTEREQUEST_ID"
        self.PROJECT_INFO = "QUOTEREQUEST_PROJECT_INFO"
        self.CUSTOMER_COMMENTS = "QUOTEREQUEST_CUSTOMER_COMMENTS"
        self.BUDGET = "QUOTEREQUEST_BUDGET"
        self.TIMEFRAME = "QUOTEREQUEST_TIMEFRAME"
        self.COMMENTS = "QUOTEREQUEST_COMMENTS"
    

    @staticmethod
    def getInstance():
        return QuoteRequestData.instance
    

    def __init__(self):
        QuoteRequestData._init_fields(self)


def _QuoteRequestData_instance():
    return QuoteRequestData()

lazy_static(QuoteRequestData, "instance", _QuoteRequestData_instance)

