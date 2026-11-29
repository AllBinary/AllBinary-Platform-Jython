# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.apache.xmlrpc

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.apache.xmlrpc.XmlRpcHandler import XmlRpcHandler


class XmlRpcClient(XmlRpcHandler):

    def _init_fields(self):
        if "url" not in vars(self): self.url = None
    

    def __init__(self, url):
        from ab.java.net.URL import URL
        XmlRpcClient._init_fields(self)
        self.url = URL(url)
    

    def getURL(self):
        from ab.java.net.URL import URL
        return self.url
    

    def setBasicAuthentication(self, user, password):
        pass
    

    # throws XmlRpcException, IOException
    def execute(self, method, params):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.NullUtil import NullUtil
        return NullUtil.getInstance().NULL_OBJECT
    

    # throws XmlRpcException, IOException
    def executeWithCrypt(self, method, params, cryptInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.init.crypt.jcehelper.CryptInterface import CryptInterface
        from ab.org.allbinary.logic.NullUtil import NullUtil
        return NullUtil.getInstance().NULL_OBJECT
# from java.io.IOException import IOException
# from java.net.MalformedURLException import MalformedURLException
# from java.net.URL import URL
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.init.crypt.jcehelper.CryptInterface import CryptInterface
# from org.allbinary.logic.NullUtil import NullUtil


